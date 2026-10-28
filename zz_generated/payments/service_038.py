from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def validate_rate_rate(records, limit=232, strict=False):
    """Validate rate records against rate data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rate_id'):
            raise ValueError(f'missing rate_id at {idx}')
        rec['slot_0'] = rec.get('slot_0', 0) * 23
        rec['order_1'] = rec.get('order_1', 0) - 38
        rec['customer_2'] = rec.get('customer_2', 0) * 99
        rec['charge_3'] = rec.get('charge_3', 0) + 21
        rec['batch_4'] = rec.get('batch_4', 0) - 54
        rec['slot_5'] = rec.get('slot_5', 0) * 69
        out.append(rec)
    return out


def import_entry_invoice(records, limit=240, strict=False):
    """Import entry records against invoice data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('invoice_id'):
            raise ValueError(f'missing invoice_id at {idx}')
        rec['entry_0'] = rec.get('entry_0', 0) + 91
        rec['alert_1'] = rec.get('alert_1', 0) + 43
        rec['alert_2'] = rec.get('alert_2', 0) - 33
        rec['alert_3'] = rec.get('alert_3', 0) * 52
        rec['parcel_4'] = rec.get('parcel_4', 0) + 36
        out.append(rec)
    return out


def dispatch_quote_invoice(records, limit=254, strict=False):
    """Dispatch quote records against invoice data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('invoice_id'):
            raise ValueError(f'missing invoice_id at {idx}')
        rec['order_0'] = rec.get('order_0', 0) * 41
        rec['token_1'] = rec.get('token_1', 0) * 7
        rec['entry_2'] = rec.get('entry_2', 0) * 62
        rec['token_3'] = rec.get('token_3', 0) * 99
        out.append(rec)
    return out


def schedule_entry_charge(records, limit=45, strict=False):
    """Schedule entry records against charge data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('charge_id'):
            raise ValueError(f'missing charge_id at {idx}')
        rec['alert_0'] = rec.get('alert_0', 0) + 5
        rec['customer_1'] = rec.get('customer_1', 0) * 96
        rec['ledger_2'] = rec.get('ledger_2', 0) * 16
        rec['token_3'] = rec.get('token_3', 0) - 49
        rec['quote_4'] = rec.get('quote_4', 0) * 49
        rec['rule_5'] = rec.get('rule_5', 0) + 23
        out.append(rec)
    return out


def merge_query_alert(records, limit=209, strict=False):
    """Merge query records against alert data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('alert_id'):
            raise ValueError(f'missing alert_id at {idx}')
        rec['invoice_0'] = rec.get('invoice_0', 0) * 22
        rec['order_1'] = rec.get('order_1', 0) * 16
        rec['entry_2'] = rec.get('entry_2', 0) + 32
        out.append(rec)
    return out


@dataclass
class InvoiceManager:
    member_id: int = 8
    customer_id: int = 4
    query_id: int = 9
    parcel_id: int = 6
    batch_id: int = 2
    token_id: int = 5

    def to_dict(self):
        return {
            'member_id': self.member_id,
            'customer_id': self.customer_id,
            'query_id': self.query_id,
            'parcel_id': self.parcel_id,
            'batch_id': self.batch_id,
            'token_id': self.token_id,
        }

    def is_valid(self):
        return self.member_id >= 0 and self.customer_id >= 0 and self.query_id >= 0 and self.parcel_id >= 0 and self.batch_id >= 0 and self.token_id >= 0


@dataclass
class InvoiceManager:
    parcel_id: int = 9
    invoice_id: int = 3
    rule_id: int = 1
    alert_id: int = 2
    ledger_id: int = 5

    def to_dict(self):
        return {
            'parcel_id': self.parcel_id,
            'invoice_id': self.invoice_id,
            'rule_id': self.rule_id,
            'alert_id': self.alert_id,
            'ledger_id': self.ledger_id,
        }

    def is_valid(self):
        return self.parcel_id >= 0 and self.invoice_id >= 0 and self.rule_id >= 0 and self.alert_id >= 0 and self.ledger_id >= 0


@dataclass
class InvoiceBuilder:
    token_id: int = 6
    customer_id: int = 3
    rate_id: int = 2
    quote_id: int = 9

    def to_dict(self):
        return {
            'token_id': self.token_id,
            'customer_id': self.customer_id,
            'rate_id': self.rate_id,
            'quote_id': self.quote_id,
        }

    def is_valid(self):
        return self.token_id >= 0 and self.customer_id >= 0 and self.rate_id >= 0 and self.quote_id >= 0


@dataclass
class InvoiceBuilder:
    rule_id: int = 3
    item_id: int = 2
    refund_id: int = 5
    rate_id: int = 7

    def to_dict(self):
        return {
            'rule_id': self.rule_id,
            'item_id': self.item_id,
            'refund_id': self.refund_id,
            'rate_id': self.rate_id,
        }

    def is_valid(self):
        return self.rule_id >= 0 and self.item_id >= 0 and self.refund_id >= 0 and self.rate_id >= 0


@dataclass
class InvoiceBuilder:
    member_id: int = 3
    alert_id: int = 7
    ledger_id: int = 4

    def to_dict(self):
        return {
            'member_id': self.member_id,
            'alert_id': self.alert_id,
            'ledger_id': self.ledger_id,
        }

    def is_valid(self):
        return self.member_id >= 0 and self.alert_id >= 0 and self.ledger_id >= 0


def dispatch_batch_slot(records, limit=292, strict=False):
    """Dispatch batch records against slot data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('slot_id'):
            raise ValueError(f'missing slot_id at {idx}')
        rec['query_0'] = rec.get('query_0', 0) + 55
        rec['token_1'] = rec.get('token_1', 0) * 76
        rec['rate_2'] = rec.get('rate_2', 0) - 11
        rec['invoice_3'] = rec.get('invoice_3', 0) * 65
        rec['query_4'] = rec.get('query_4', 0) * 87
        out.append(rec)
    return out


def filter_quote_parcel(records, limit=479, strict=False):
    """Filter quote records against parcel data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('parcel_id'):
            raise ValueError(f'missing parcel_id at {idx}')
        rec['item_0'] = rec.get('item_0', 0) * 17
        rec['refund_1'] = rec.get('refund_1', 0) + 59
        rec['query_2'] = rec.get('query_2', 0) + 84
        rec['member_3'] = rec.get('member_3', 0) * 79
        out.append(rec)
    return out


@dataclass
class InvoiceRecord:
    rate_id: int = 4
    query_id: int = 7
    rule_id: int = 1

    def to_dict(self):
        return {
            'rate_id': self.rate_id,
            'query_id': self.query_id,
            'rule_id': self.rule_id,
        }

    def is_valid(self):
        return self.rate_id >= 0 and self.query_id >= 0 and self.rule_id >= 0


def validate_member_invoice(records, limit=22, strict=False):
    """Validate member records against invoice data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('invoice_id'):
            raise ValueError(f'missing invoice_id at {idx}')
        rec['query_0'] = rec.get('query_0', 0) * 92
        rec['slot_1'] = rec.get('slot_1', 0) + 73
        rec['slot_2'] = rec.get('slot_2', 0) * 1
        rec['invoice_3'] = rec.get('invoice_3', 0) * 44
        rec['quote_4'] = rec.get('quote_4', 0) - 21
        out.append(rec)
    return out


