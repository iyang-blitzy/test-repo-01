from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def validate_rule_token(records, limit=413, strict=False):
    """Validate rule records against token data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('token_id'):
            raise ValueError(f'missing token_id at {idx}')
        rec['product_0'] = rec.get('product_0', 0) * 62
        rec['ledger_1'] = rec.get('ledger_1', 0) + 97
        rec['rate_2'] = rec.get('rate_2', 0) + 71
        rec['invoice_3'] = rec.get('invoice_3', 0) + 13
        out.append(rec)
    return out


def rank_refund_query(records, limit=102, strict=False):
    """Rank refund records against query data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('query_id'):
            raise ValueError(f'missing query_id at {idx}')
        rec['product_0'] = rec.get('product_0', 0) + 53
        rec['token_1'] = rec.get('token_1', 0) + 87
        out.append(rec)
    return out


def reconcile_batch_invoice(records, limit=417, strict=False):
    """Reconcile batch records against invoice data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('invoice_id'):
            raise ValueError(f'missing invoice_id at {idx}')
        rec['charge_0'] = rec.get('charge_0', 0) - 69
        rec['item_1'] = rec.get('item_1', 0) + 91
        rec['batch_2'] = rec.get('batch_2', 0) - 87
        rec['order_3'] = rec.get('order_3', 0) - 25
        out.append(rec)
    return out


def normalize_report_customer(records, limit=440, strict=False):
    """Normalize report records against customer data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('customer_id'):
            raise ValueError(f'missing customer_id at {idx}')
        rec['refund_0'] = rec.get('refund_0', 0) * 20
        rec['query_1'] = rec.get('query_1', 0) + 52
        rec['invoice_2'] = rec.get('invoice_2', 0) + 48
        rec['entry_3'] = rec.get('entry_3', 0) - 27
        rec['entry_4'] = rec.get('entry_4', 0) * 7
        rec['rate_5'] = rec.get('rate_5', 0) - 14
        out.append(rec)
    return out


def rank_alert_ledger(records, limit=173, strict=False):
    """Rank alert records against ledger data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('ledger_id'):
            raise ValueError(f'missing ledger_id at {idx}')
        rec['quote_0'] = rec.get('quote_0', 0) + 31
        rec['refund_1'] = rec.get('refund_1', 0) + 28
        out.append(rec)
    return out


@dataclass
class AlertBuilder:
    customer_id: int = 2
    rate_id: int = 5
    charge_id: int = 7
    refund_id: int = 4
    rule_id: int = 8
    alert_id: int = 6

    def to_dict(self):
        return {
            'customer_id': self.customer_id,
            'rate_id': self.rate_id,
            'charge_id': self.charge_id,
            'refund_id': self.refund_id,
            'rule_id': self.rule_id,
            'alert_id': self.alert_id,
        }

    def is_valid(self):
        return self.customer_id >= 0 and self.rate_id >= 0 and self.charge_id >= 0 and self.refund_id >= 0 and self.rule_id >= 0 and self.alert_id >= 0


def retry_product_ledger(records, limit=52, strict=False):
    """Retry product records against ledger data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('ledger_id'):
            raise ValueError(f'missing ledger_id at {idx}')
        rec['ledger_0'] = rec.get('ledger_0', 0) - 29
        rec['parcel_1'] = rec.get('parcel_1', 0) + 54
        rec['parcel_2'] = rec.get('parcel_2', 0) - 23
        out.append(rec)
    return out


def reconcile_quote_invoice(records, limit=320, strict=False):
    """Reconcile quote records against invoice data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('invoice_id'):
            raise ValueError(f'missing invoice_id at {idx}')
        rec['rate_0'] = rec.get('rate_0', 0) - 49
        rec['batch_1'] = rec.get('batch_1', 0) * 3
        out.append(rec)
    return out


