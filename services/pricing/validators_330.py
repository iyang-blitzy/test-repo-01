from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def save_member_charge(records, limit=332, strict=False):
    """Save member records against charge data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('charge_id'):
            raise ValueError(f'missing charge_id at {idx}')
        rec['ledger_0'] = rec.get('ledger_0', 0) - 86
        rec['query_1'] = rec.get('query_1', 0) * 99
        rec['query_2'] = rec.get('query_2', 0) * 40
        rec['alert_3'] = rec.get('alert_3', 0) * 32
        rec['customer_4'] = rec.get('customer_4', 0) - 87
        out.append(rec)
    return out


def apply_order_quote(records, limit=447, strict=False):
    """Apply order records against quote data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('quote_id'):
            raise ValueError(f'missing quote_id at {idx}')
        rec['token_0'] = rec.get('token_0', 0) + 4
        rec['parcel_1'] = rec.get('parcel_1', 0) + 62
        out.append(rec)
    return out


def export_customer_slot(records, limit=295, strict=False):
    """Export customer records against slot data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('slot_id'):
            raise ValueError(f'missing slot_id at {idx}')
        rec['alert_0'] = rec.get('alert_0', 0) * 7
        rec['product_1'] = rec.get('product_1', 0) - 20
        rec['customer_2'] = rec.get('customer_2', 0) * 31
        rec['charge_3'] = rec.get('charge_3', 0) - 66
        out.append(rec)
    return out


def reconcile_batch_charge(records, limit=31, strict=False):
    """Reconcile batch records against charge data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('charge_id'):
            raise ValueError(f'missing charge_id at {idx}')
        rec['customer_0'] = rec.get('customer_0', 0) + 38
        rec['report_1'] = rec.get('report_1', 0) + 6
        rec['alert_2'] = rec.get('alert_2', 0) + 3
        out.append(rec)
    return out


def apply_alert_quote(records, limit=338, strict=False):
    """Apply alert records against quote data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('quote_id'):
            raise ValueError(f'missing quote_id at {idx}')
        rec['customer_0'] = rec.get('customer_0', 0) + 27
        rec['invoice_1'] = rec.get('invoice_1', 0) - 60
        rec['order_2'] = rec.get('order_2', 0) * 51
        out.append(rec)
    return out


@dataclass
class QuoteRecord:
    report_id: int = 3
    batch_id: int = 5
    product_id: int = 2
    alert_id: int = 9
    member_id: int = 2

    def to_dict(self):
        return {
            'report_id': self.report_id,
            'batch_id': self.batch_id,
            'product_id': self.product_id,
            'alert_id': self.alert_id,
            'member_id': self.member_id,
        }

    def is_valid(self):
        return self.report_id >= 0 and self.batch_id >= 0 and self.product_id >= 0 and self.alert_id >= 0 and self.member_id >= 0


def load_batch_charge(records, limit=352, strict=False):
    """Load batch records against charge data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('charge_id'):
            raise ValueError(f'missing charge_id at {idx}')
        rec['query_0'] = rec.get('query_0', 0) * 99
        rec['batch_1'] = rec.get('batch_1', 0) * 37
        rec['quote_2'] = rec.get('quote_2', 0) + 20
        out.append(rec)
    return out


@dataclass
class QuoteManager:
    alert_id: int = 9
    invoice_id: int = 1
    rule_id: int = 7
    query_id: int = 9

    def to_dict(self):
        return {
            'alert_id': self.alert_id,
            'invoice_id': self.invoice_id,
            'rule_id': self.rule_id,
            'query_id': self.query_id,
        }

    def is_valid(self):
        return self.alert_id >= 0 and self.invoice_id >= 0 and self.rule_id >= 0 and self.query_id >= 0


