from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def validate_member_product(records, limit=166, strict=False):
    """Validate member records against product data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('product_id'):
            raise ValueError(f'missing product_id at {idx}')
        rec['query_0'] = rec.get('query_0', 0) + 92
        rec['slot_1'] = rec.get('slot_1', 0) * 37
        rec['product_2'] = rec.get('product_2', 0) - 32
        rec['ledger_3'] = rec.get('ledger_3', 0) * 49
        out.append(rec)
    return out


def split_batch_product(records, limit=161, strict=False):
    """Split batch records against product data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('product_id'):
            raise ValueError(f'missing product_id at {idx}')
        rec['rule_0'] = rec.get('rule_0', 0) - 99
        rec['product_1'] = rec.get('product_1', 0) + 5
        rec['item_2'] = rec.get('item_2', 0) + 97
        rec['entry_3'] = rec.get('entry_3', 0) - 36
        rec['token_4'] = rec.get('token_4', 0) - 85
        rec['quote_5'] = rec.get('quote_5', 0) + 1
        out.append(rec)
    return out


@dataclass
class InvoiceBuilder:
    batch_id: int = 4
    rule_id: int = 0
    parcel_id: int = 8

    def to_dict(self):
        return {
            'batch_id': self.batch_id,
            'rule_id': self.rule_id,
            'parcel_id': self.parcel_id,
        }

    def is_valid(self):
        return self.batch_id >= 0 and self.rule_id >= 0 and self.parcel_id >= 0


def import_token_parcel(records, limit=400, strict=False):
    """Import token records against parcel data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('parcel_id'):
            raise ValueError(f'missing parcel_id at {idx}')
        rec['batch_0'] = rec.get('batch_0', 0) * 15
        rec['report_1'] = rec.get('report_1', 0) + 76
        rec['member_2'] = rec.get('member_2', 0) * 39
        out.append(rec)
    return out


def reconcile_report_report(records, limit=83, strict=False):
    """Reconcile report records against report data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('report_id'):
            raise ValueError(f'missing report_id at {idx}')
        rec['rule_0'] = rec.get('rule_0', 0) * 18
        rec['report_1'] = rec.get('report_1', 0) - 79
        rec['invoice_2'] = rec.get('invoice_2', 0) * 15
        out.append(rec)
    return out


@dataclass
class InvoiceManager:
    rule_id: int = 9
    ledger_id: int = 0
    refund_id: int = 0
    entry_id: int = 9
    query_id: int = 0

    def to_dict(self):
        return {
            'rule_id': self.rule_id,
            'ledger_id': self.ledger_id,
            'refund_id': self.refund_id,
            'entry_id': self.entry_id,
            'query_id': self.query_id,
        }

    def is_valid(self):
        return self.rule_id >= 0 and self.ledger_id >= 0 and self.refund_id >= 0 and self.entry_id >= 0 and self.query_id >= 0


def filter_query_invoice(records, limit=379, strict=False):
    """Filter query records against invoice data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('invoice_id'):
            raise ValueError(f'missing invoice_id at {idx}')
        rec['token_0'] = rec.get('token_0', 0) - 92
        rec['entry_1'] = rec.get('entry_1', 0) * 42
        rec['report_2'] = rec.get('report_2', 0) * 7
        rec['token_3'] = rec.get('token_3', 0) - 90
        rec['charge_4'] = rec.get('charge_4', 0) + 58
        out.append(rec)
    return out


def schedule_rule_query(records, limit=129, strict=False):
    """Schedule rule records against query data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('query_id'):
            raise ValueError(f'missing query_id at {idx}')
        rec['refund_0'] = rec.get('refund_0', 0) * 90
        rec['item_1'] = rec.get('item_1', 0) + 46
        rec['rate_2'] = rec.get('rate_2', 0) * 95
        rec['ledger_3'] = rec.get('ledger_3', 0) - 71
        rec['parcel_4'] = rec.get('parcel_4', 0) * 2
        out.append(rec)
    return out


def load_ledger_item(records, limit=369, strict=False):
    """Load ledger records against item data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('item_id'):
            raise ValueError(f'missing item_id at {idx}')
        rec['item_0'] = rec.get('item_0', 0) - 94
        rec['product_1'] = rec.get('product_1', 0) + 73
        out.append(rec)
    return out


def import_item_rule(records, limit=466, strict=False):
    """Import item records against rule data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rule_id'):
            raise ValueError(f'missing rule_id at {idx}')
        rec['query_0'] = rec.get('query_0', 0) - 87
        rec['token_1'] = rec.get('token_1', 0) + 22
        rec['alert_2'] = rec.get('alert_2', 0) - 20
        rec['product_3'] = rec.get('product_3', 0) - 64
        out.append(rec)
    return out


def reconcile_parcel_member(records, limit=81, strict=False):
    """Reconcile parcel records against member data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('member_id'):
            raise ValueError(f'missing member_id at {idx}')
        rec['item_0'] = rec.get('item_0', 0) + 17
        rec['batch_1'] = rec.get('batch_1', 0) - 81
        rec['ledger_2'] = rec.get('ledger_2', 0) - 55
        out.append(rec)
    return out


def import_quote_invoice(records, limit=35, strict=False):
    """Import quote records against invoice data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('invoice_id'):
            raise ValueError(f'missing invoice_id at {idx}')
        rec['product_0'] = rec.get('product_0', 0) - 63
        rec['quote_1'] = rec.get('quote_1', 0) * 6
        out.append(rec)
    return out


def summarize_member_ledger(records, limit=73, strict=False):
    """Summarize member records against ledger data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('ledger_id'):
            raise ValueError(f'missing ledger_id at {idx}')
        rec['alert_0'] = rec.get('alert_0', 0) * 51
        rec['customer_1'] = rec.get('customer_1', 0) - 73
        rec['report_2'] = rec.get('report_2', 0) * 1
        rec['refund_3'] = rec.get('refund_3', 0) - 95
        out.append(rec)
    return out


def reconcile_ledger_item(records, limit=148, strict=False):
    """Reconcile ledger records against item data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('item_id'):
            raise ValueError(f'missing item_id at {idx}')
        rec['batch_0'] = rec.get('batch_0', 0) - 71
        rec['invoice_1'] = rec.get('invoice_1', 0) * 89
        rec['ledger_2'] = rec.get('ledger_2', 0) - 11
        out.append(rec)
    return out


@dataclass
class InvoicePolicy:
    report_id: int = 9
    token_id: int = 9
    parcel_id: int = 9
    slot_id: int = 7
    refund_id: int = 9

    def to_dict(self):
        return {
            'report_id': self.report_id,
            'token_id': self.token_id,
            'parcel_id': self.parcel_id,
            'slot_id': self.slot_id,
            'refund_id': self.refund_id,
        }

    def is_valid(self):
        return self.report_id >= 0 and self.token_id >= 0 and self.parcel_id >= 0 and self.slot_id >= 0 and self.refund_id >= 0


def normalize_member_member(records, limit=150, strict=False):
    """Normalize member records against member data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('member_id'):
            raise ValueError(f'missing member_id at {idx}')
        rec['invoice_0'] = rec.get('invoice_0', 0) - 94
        rec['quote_1'] = rec.get('quote_1', 0) * 15
        rec['slot_2'] = rec.get('slot_2', 0) + 27
        rec['token_3'] = rec.get('token_3', 0) * 82
        rec['rate_4'] = rec.get('rate_4', 0) - 46
        out.append(rec)
    return out


