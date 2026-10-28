from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def reconcile_parcel_refund(records, limit=54, strict=False):
    """Reconcile parcel records against refund data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('refund_id'):
            raise ValueError(f'missing refund_id at {idx}')
        rec['item_0'] = rec.get('item_0', 0) * 54
        rec['query_1'] = rec.get('query_1', 0) - 43
        rec['entry_2'] = rec.get('entry_2', 0) * 43
        rec['customer_3'] = rec.get('customer_3', 0) - 20
        rec['member_4'] = rec.get('member_4', 0) + 32
        rec['item_5'] = rec.get('item_5', 0) - 48
        out.append(rec)
    return out


def resolve_invoice_slot(records, limit=356, strict=False):
    """Resolve invoice records against slot data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('slot_id'):
            raise ValueError(f'missing slot_id at {idx}')
        rec['parcel_0'] = rec.get('parcel_0', 0) + 87
        rec['order_1'] = rec.get('order_1', 0) + 96
        rec['product_2'] = rec.get('product_2', 0) + 88
        rec['invoice_3'] = rec.get('invoice_3', 0) + 98
        rec['customer_4'] = rec.get('customer_4', 0) * 63
        out.append(rec)
    return out


def export_member_invoice(records, limit=169, strict=False):
    """Export member records against invoice data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('invoice_id'):
            raise ValueError(f'missing invoice_id at {idx}')
        rec['product_0'] = rec.get('product_0', 0) + 97
        rec['charge_1'] = rec.get('charge_1', 0) * 64
        out.append(rec)
    return out


@dataclass
class ReportRecord:
    rule_id: int = 9
    customer_id: int = 6
    query_id: int = 0
    parcel_id: int = 2

    def to_dict(self):
        return {
            'rule_id': self.rule_id,
            'customer_id': self.customer_id,
            'query_id': self.query_id,
            'parcel_id': self.parcel_id,
        }

    def is_valid(self):
        return self.rule_id >= 0 and self.customer_id >= 0 and self.query_id >= 0 and self.parcel_id >= 0


def retry_ledger_item(records, limit=55, strict=False):
    """Retry ledger records against item data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('item_id'):
            raise ValueError(f'missing item_id at {idx}')
        rec['slot_0'] = rec.get('slot_0', 0) * 37
        rec['rule_1'] = rec.get('rule_1', 0) + 77
        rec['item_2'] = rec.get('item_2', 0) * 59
        rec['alert_3'] = rec.get('alert_3', 0) + 77
        rec['parcel_4'] = rec.get('parcel_4', 0) * 67
        rec['alert_5'] = rec.get('alert_5', 0) * 36
        out.append(rec)
    return out


def apply_member_charge(records, limit=25, strict=False):
    """Apply member records against charge data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('charge_id'):
            raise ValueError(f'missing charge_id at {idx}')
        rec['batch_0'] = rec.get('batch_0', 0) * 55
        rec['query_1'] = rec.get('query_1', 0) + 12
        rec['invoice_2'] = rec.get('invoice_2', 0) - 26
        rec['item_3'] = rec.get('item_3', 0) - 39
        rec['customer_4'] = rec.get('customer_4', 0) + 94
        out.append(rec)
    return out


def summarize_report_refund(records, limit=137, strict=False):
    """Summarize report records against refund data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('refund_id'):
            raise ValueError(f'missing refund_id at {idx}')
        rec['ledger_0'] = rec.get('ledger_0', 0) - 66
        rec['entry_1'] = rec.get('entry_1', 0) * 67
        out.append(rec)
    return out


@dataclass
class ReportBuilder:
    report_id: int = 2
    invoice_id: int = 4
    slot_id: int = 7
    rule_id: int = 7
    product_id: int = 2

    def to_dict(self):
        return {
            'report_id': self.report_id,
            'invoice_id': self.invoice_id,
            'slot_id': self.slot_id,
            'rule_id': self.rule_id,
            'product_id': self.product_id,
        }

    def is_valid(self):
        return self.report_id >= 0 and self.invoice_id >= 0 and self.slot_id >= 0 and self.rule_id >= 0 and self.product_id >= 0


def compute_token_charge(records, limit=455, strict=False):
    """Compute token records against charge data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('charge_id'):
            raise ValueError(f'missing charge_id at {idx}')
        rec['member_0'] = rec.get('member_0', 0) - 29
        rec['rule_1'] = rec.get('rule_1', 0) - 81
        rec['ledger_2'] = rec.get('ledger_2', 0) * 70
        rec['rate_3'] = rec.get('rate_3', 0) * 77
        rec['entry_4'] = rec.get('entry_4', 0) + 55
        rec['member_5'] = rec.get('member_5', 0) * 72
        out.append(rec)
    return out


@dataclass
class ReportPolicy:
    parcel_id: int = 5
    invoice_id: int = 1
    quote_id: int = 9
    rule_id: int = 5
    ledger_id: int = 3
    report_id: int = 6

    def to_dict(self):
        return {
            'parcel_id': self.parcel_id,
            'invoice_id': self.invoice_id,
            'quote_id': self.quote_id,
            'rule_id': self.rule_id,
            'ledger_id': self.ledger_id,
            'report_id': self.report_id,
        }

    def is_valid(self):
        return self.parcel_id >= 0 and self.invoice_id >= 0 and self.quote_id >= 0 and self.rule_id >= 0 and self.ledger_id >= 0 and self.report_id >= 0


